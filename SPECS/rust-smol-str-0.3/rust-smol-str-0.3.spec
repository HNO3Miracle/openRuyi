# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name smol_str
%global full_version 0.3.5
%global pkgname smol-str-0.3

Name:           rust-smol-str-0.3
Version:        0.3.5
Release:        %autorelease
Summary:        Rust crate "smol_str"
License:        MIT OR Apache-2.0
URL:            https://github.com/rust-lang/rust-analyzer/tree/master/lib/smol_str
#!RemoteAsset:  sha256:0f7a918bd2a9951d18ee6e48f076843e8e73a9a5d22cf05bcd4b7a81bdd04e17
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "smol_str"

%package     -n %{name}+arbitrary
Summary:        Small-string optimized string type with O(1) clone - feature "arbitrary"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(arbitrary-1/default) >= 1.3.0
Provides:       crate(%{pkgname}/arbitrary) = %{version}

%description -n %{name}+arbitrary
This metapackage enables feature "arbitrary" for the Rust smol_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+borsh
Summary:        Small-string optimized string type with O(1) clone - feature "borsh"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(borsh-1) >= 1.4.0
Provides:       crate(%{pkgname}/borsh) = %{version}

%description -n %{name}+borsh
This metapackage enables feature "borsh" for the Rust smol_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Small-string optimized string type with O(1) clone - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1) >= 1.0.220
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust smol_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Small-string optimized string type with O(1) clone - feature "std" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(borsh-1/std) >= 1.4.0
Requires:       crate(serde-core-1/std) >= 1.0.220
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust smol_str crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
