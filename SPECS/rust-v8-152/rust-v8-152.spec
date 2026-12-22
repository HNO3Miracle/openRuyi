# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name v8
%global full_version 152.2.0
%global pkgname v8-152

Name:           rust-v8-152
Version:        152.2.0
Release:        %autorelease
Summary:        Rust crate "v8"
# rusty_v8 is MIT and V8 is BSD-3-Clause. The crate also bundles these parts:
#   abseil-cpp, wasm-api: Apache-2.0
#   dragonbox: Apache-2.0 WITH LLVM-exception OR BSL-1.0
#   fast_float: Apache-2.0 OR BSL-1.0 OR MIT
#   highway: Apache-2.0 OR BSD-3-Clause, and CC0-1.0 for random-inl.h
#   icu: Unicode-3.0 AND ICU
#   libc++, libc++abi, libunwind, llvm-libc: Apache-2.0 WITH LLVM-exception
#   libc++/src/src/ryu: also BSL-1.0
#   rapidhash: BSD-2-Clause, and Unlicense for secret.h
#   siphash: CC0-1.0
#   array-sort.tq: Python-2.0
#   fdlibm: SunPro
#   valgrind.h: bzip2-1.0.6
License:        %{shrink:
    MIT AND BSD-3-Clause AND BSD-2-Clause AND Apache-2.0
    AND (Apache-2.0 WITH LLVM-exception) AND BSL-1.0
    AND (Apache-2.0 WITH LLVM-exception OR BSL-1.0)
    AND (Apache-2.0 OR BSL-1.0 OR MIT)
    AND (Apache-2.0 OR BSD-3-Clause) AND (Apache-2.0 OR MIT)
    AND CC0-1.0 AND ICU AND Python-2.0 AND SunPro AND Unicode-3.0
    AND Unlicense AND bzip2-1.0.6
    }
URL:            https://github.com/denoland/rusty_v8
#!RemoteAsset:  sha256:a10fe1a92da5c32c7c7f838ce36c0ccfcfd5edf0865b58bdde820aa64cea9888
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
# The crate does not include any license file.
Source1:        LICENSE
Source2:        LICENSE.third-party
BuildArch:      noarch
BuildSystem:    rustcrates

# Align cppgc::Member storage with its C++ representation.
# https://github.com/denoland/rusty_v8/commit/f5c654ef9c90398a5f3ee6ba5c3965327b663577
Patch1000:      1000-fix-member-alignment-in-cppgc-2092.patch
# Skip downloads that a native build with system toolchains does not need.
Patch2000:      2000-build-Allow-a-native-build-without-network-access.patch
# The crate does not include the Rust sources that GN needs to build Temporal.
Patch2001:      2001-build-Support-an-installed-temporal_capi-library.patch
# Our Clang keeps its runtime libraries in *-openruyi-linux directories.
Patch2002:      2002-build-Find-compiler-rt-in-the-openRuyi-directory-lay.patch

BuildRequires:  rust-rpm-macros

Requires:       crate(bindgen-0.72/default) >= 0.72.0
Requires:       crate(bitflags-2/default) >= 2.5.0
Requires:       crate(fslock-0.2/default) >= 0.2.0
Requires:       crate(gzip-header-1/default) >= 1.0.0
Requires:       crate(home-0.5/default) >= 0.5.0
Requires:       crate(miniz-oxide-0.8/default) >= 0.8.8
Requires:       crate(paste-1/default) >= 1.0.0
Requires:       crate(temporal-capi-0.2/default) >= 0.2.3
Requires:       crate(temporal-capi-0.2/zoneinfo64) >= 0.2.3
Requires:       crate(which-6/default) >= 6.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/simdutf) = %{version}
Provides:       crate(%{pkgname}/use-custom-libcxx) = %{version}
Provides:       crate(%{pkgname}/v8-enable-pointer-compression) = %{version}
Provides:       crate(%{pkgname}/v8-enable-sandbox) = %{version}
Provides:       crate(%{pkgname}/v8-enable-v8-checks) = %{version}

%description
Source code for takopackized Rust crate "v8"

%prep -a
# These files are under APSL-2.0 and the GPL. A build for Linux does not use them.
rm -r third_party/partition_alloc/src/partition_alloc/third_party/apple_apsl
rm third_party/icu/source/config.guess third_party/icu/source/config.sub
cp -p %{SOURCE1} %{SOURCE2} .

%files
%license LICENSE LICENSE.third-party
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
