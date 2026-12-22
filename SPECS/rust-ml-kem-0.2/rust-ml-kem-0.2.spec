# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name ml-kem
%global full_version 0.2.3
%global pkgname ml-kem-0.2

Name:           rust-ml-kem-0.2
Version:        0.2.3
Release:        %autorelease
Summary:        Rust crate "ml-kem"
License:        Apache-2.0 OR MIT
URL:            https://github.com/RustCrypto/KEMs/tree/master/ml-kem
#!RemoteAsset:  sha256:8de49b3df74c35498c0232031bb7e85f9389f913e2796169c8ab47a53993a18f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# A prerelease requirement maps to a capability of its own; use the stable
# release that Cargo.lock selects as well.
Patch2000:      2000-Cargo.toml-require-the-stable-hybrid-array-0.2.patch

BuildRequires:  rust-rpm-macros

Requires:       crate(hybrid-array-0.2/default) >= 0.2.3
Requires:       crate(hybrid-array-0.2/extra-sizes) >= 0.2.3
Requires:       crate(kem-0.3.0-pre.0/default) >= 0.3.0-pre.0
Requires:       crate(rand-core-0.6/default) >= 0.6.4
Requires:       crate(sha3-0.10) >= 0.10.8

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/deterministic) = %{version}

%description
Source code for takopackized Rust crate "ml-kem"

%package     -n %{name}+std
Summary:        Pure Rust implementation of the Module-Lattice-Based Key-Encapsulation Mechanism Standard (formerly known as Kyber) as described in FIPS 203 - feature "std" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sha3-0.10/std) >= 0.10.8
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust ml-kem crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+zeroize
Summary:        Pure Rust implementation of the Module-Lattice-Based Key-Encapsulation Mechanism Standard (formerly known as Kyber) as described in FIPS 203 - feature "zeroize"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zeroize-1) >= 1.8.1
Provides:       crate(%{pkgname}/zeroize) = %{version}

%description -n %{name}+zeroize
This metapackage enables feature "zeroize" for the Rust ml-kem crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
