# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name starlark
%global full_version 0.14.2
%global pkgname starlark-0.14

Name:           rust-starlark-0.14
Version:        0.14.2
Release:        %autorelease
Summary:        Rust crate "starlark"
License:        Apache-2.0
URL:            https://github.com/facebook/starlark-rust
#!RemoteAsset:  sha256:9062e866918dc4c9701c98ac99f7f4fa9e4b3b4edce306e147393bc75458c4fc
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# The packaged blake3 is newer than the exact version upstream pins.
Patch2000:      2000-Cargo.toml-allow-newer-blake3-1.x-releases.patch

BuildRequires:  rust-rpm-macros

Requires:       crate(allocative-0.3/bumpalo) >= 0.3.6
Requires:       crate(allocative-0.3/default) >= 0.3.6
Requires:       crate(allocative-0.3/num-bigint) >= 0.3.6
Requires:       crate(anyhow-1/default) >= 1.0.65
Requires:       crate(blake3-1/default) >= 1.8.2
Requires:       crate(blake3-1/rayon) >= 1.8.2
Requires:       crate(blake3-1/std) >= 1.8.2
Requires:       crate(blake3-1/traits-preview) >= 1.8.2
Requires:       crate(bumpalo-3/default) >= 3.8.0
Requires:       crate(cmp-any-0.8/default) >= 0.8.1
Requires:       crate(dashmap-6/default) >= 6.1.0
Requires:       crate(debugserver-types-0.5/default) >= 0.5.0
Requires:       crate(derivative-2/default) >= 2.2.0
Requires:       crate(derive-more-1/default) >= 1.0.0
Requires:       crate(derive-more-1/full) >= 1.0.0
Requires:       crate(display-container-0.9/default) >= 0.9.0
Requires:       crate(dupe-0.9/default) >= 0.9.1
Requires:       crate(either-1/default) >= 1.8.0
Requires:       crate(erased-serde-0.3/default) >= 0.3.12
Requires:       crate(hashbrown-0.16/default) >= 0.16.1
Requires:       crate(indexmap-2/default) >= 2.2.0
Requires:       crate(inventory-0.3/default) >= 0.3.8
Requires:       crate(itertools-0.14/default) >= 0.14.0
Requires:       crate(maplit-1/default) >= 1.0.2
Requires:       crate(memoffset-0.9/default) >= 0.9.1
Requires:       crate(num-bigint-0.4/default) >= 0.4.6
Requires:       crate(num-bigint-0.4/serde) >= 0.4.6
Requires:       crate(num-traits-0.2/default) >= 0.2.0
Requires:       crate(once-cell-1/default) >= 1.21.4
Requires:       crate(pagable-0.4/default) >= 0.4.1
Requires:       crate(paste-1/default) >= 1.0.0
Requires:       crate(ref-cast-1/default) >= 1.0.18
Requires:       crate(regex-1/default) >= 1.5.4
Requires:       crate(rustyline-14/default) >= 14.0.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-json-1/arbitrary-precision) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(starlark-derive-0.14/default) >= 0.14.2
Requires:       crate(starlark-map-0.14/default) >= 0.14.2
Requires:       crate(starlark-map-0.14/pagable-dep) >= 0.14.2
Requires:       crate(starlark-syntax-0.14/default) >= 0.14.2
Requires:       crate(static-assertions-1/default) >= 1.1.0
Requires:       crate(strong-hash-0.1/default) >= 0.1.0
Requires:       crate(strsim-0.10/default) >= 0.10.0
Requires:       crate(textwrap-0.11/default) >= 0.11.0
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/pagable) = %{version}

%description
Source code for takopackized Rust crate "starlark"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
